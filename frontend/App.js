import { useState } from 'react';
import { Button, StyleSheet, Text, View } from 'react-native';

const SERVER_URL = process.env.EXPO_PUBLIC_API_URL;

export default function App() {
  const [result, setResult] = useState('버튼을 눌러 보세요');

  const testServer = async () => {
    try {
      const res = await fetch(`${SERVER_URL}/api/check`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: '테스트 문자입니다' }),
      });
      const data = await res.json();
      setResult(data.explanation);
    } catch (e) {
      setResult('연결 실패: ' + e.message);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>피싱제로</Text>
      <Button title="서버 연결 테스트" onPress={testServer} />
      <Text>{result}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, alignItems: 'center', justifyContent: 'center', gap: 16 },
  title: { fontSize: 24, fontWeight: 'bold' },
});