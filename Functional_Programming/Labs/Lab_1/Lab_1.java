import java.util.List;
import java.util.Optional;
import java.util.function.Predicate;
import java.util.stream.Collectors;

public final class Lab_1 {

    public static Optional<Boolean> isPalindrome(String word){
        return Optional.ofNullable(word)
            .map(String::toLowerCase)
            .map(s -> palindromeCheck(s, 0, s.length() - 1));
    }

    private static boolean palindromeCheck(String s, int left, int right){
        if (left >= right) return true;
        if (s.charAt(left) != s.charAt(right)) return false;
        return palindromeCheck(s, left + 1, right - 1);
    }


    private static final Predicate<String> NOT_BLANK = ch -> !ch.isBlank();

    public static Optional<String> removeSpaces(String word){
        return Optional.ofNullable(word)
            .map(s -> List.of(s.split(""))
                .stream()
                .filter(NOT_BLANK)
                .collect(Collectors.joining()));
    }



    public static void main(String[] args) {
        System.out.println(isPalindrome("Level"));
        System.out.println(isPalindrome("Hello"));
        System.out.println(isPalindrome(null));

        System.out.println(removeSpaces("a b c"));
        System.out.println(removeSpaces("   some  string   with   spaces"));
        System.out.println(removeSpaces(null));
    }
}
